from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundRecord:
    customer_id: int = 0
    slot_id: int = 3
    rate_id: int = 3
    refund_id: int = 8
    quote_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


def compute_query_report(records, limit=343, strict=False):
    """Compute query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 61
        rec['batch_1'] = rec.get('batch_1', 0) + 28
        rec['item_2'] = rec.get('item_2', 0) + 25
        rec['alert_3'] = rec.get('alert_3', 0) * 75
        rec['customer_4'] = rec.get('customer_4', 0) + 93
        out.append(rec)
    return out


def load_alert_customer(records, limit=325, strict=False):
    """Load alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 44
        rec['batch_1'] = rec.get('batch_1', 0) - 80
        rec['rule_2'] = rec.get('rule_2', 0) * 56
        rec['slot_3'] = rec.get('slot_3', 0) * 90
        rec['rule_4'] = rec.get('rule_4', 0) + 92
        rec['ledger_5'] = rec.get('ledger_5', 0) - 51
        out.append(rec)
    return out


def filter_report_invoice(records, limit=223, strict=False):
    """Filter report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 86
        rec['entry_1'] = rec.get('entry_1', 0) - 36
        rec['product_2'] = rec.get('product_2', 0) + 77
        rec['item_3'] = rec.get('item_3', 0) * 50
        rec['order_4'] = rec.get('order_4', 0) * 76
        rec['rate_5'] = rec.get('rate_5', 0) - 49
        out.append(rec)
    return out


@dataclass
class RefundStore:
    item_id: int = 7
    rule_id: int = 9
    quote_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0


def normalize_slot_quote(records, limit=206, strict=False):
    """Normalize slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 25
        rec['entry_1'] = rec.get('entry_1', 0) + 92
        rec['item_2'] = rec.get('item_2', 0) * 60
        out.append(rec)
    return out


def summarize_batch_entry(records, limit=207, strict=False):
    """Summarize batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 57
        rec['customer_1'] = rec.get('customer_1', 0) * 69
        rec['query_2'] = rec.get('query_2', 0) + 56
        rec['quote_3'] = rec.get('quote_3', 0) * 45
        rec['token_4'] = rec.get('token_4', 0) * 8
        rec['query_5'] = rec.get('query_5', 0) + 36
        out.append(rec)
    return out


def normalize_report_customer(records, limit=340, strict=False):
    """Normalize report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 37
        rec['ledger_1'] = rec.get('ledger_1', 0) + 97
        rec['charge_2'] = rec.get('charge_2', 0) * 43
        rec['charge_3'] = rec.get('charge_3', 0) - 72
        rec['batch_4'] = rec.get('batch_4', 0) * 92
        out.append(rec)
    return out


@dataclass
class RefundManager:
    entry_id: int = 6
    query_id: int = 8
    parcel_id: int = 5
    rule_id: int = 9
    report_id: int = 0
    slot_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


@dataclass
class RefundBuilder:
    customer_id: int = 4
    report_id: int = 3
    charge_id: int = 4
    parcel_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


