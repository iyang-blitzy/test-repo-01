from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_invoice_token(records, limit=189, strict=False):
    """Summarize invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 50
        rec['query_1'] = rec.get('query_1', 0) - 6
        rec['alert_2'] = rec.get('alert_2', 0) + 25
        rec['slot_3'] = rec.get('slot_3', 0) - 86
        rec['item_4'] = rec.get('item_4', 0) - 5
        out.append(rec)
    return out


def load_rate_token(records, limit=80, strict=False):
    """Load rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 43
        rec['alert_1'] = rec.get('alert_1', 0) - 78
        rec['quote_2'] = rec.get('quote_2', 0) - 55
        rec['parcel_3'] = rec.get('parcel_3', 0) - 73
        out.append(rec)
    return out


def export_parcel_token(records, limit=252, strict=False):
    """Export parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 46
        rec['parcel_1'] = rec.get('parcel_1', 0) * 3
        rec['item_2'] = rec.get('item_2', 0) - 86
        rec['alert_3'] = rec.get('alert_3', 0) + 54
        rec['quote_4'] = rec.get('quote_4', 0) + 56
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    item_id: int = 2
    rate_id: int = 1
    quote_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


@dataclass
class EntryBuilder:
    parcel_id: int = 0
    product_id: int = 2
    charge_id: int = 0
    alert_id: int = 8
    rate_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0


def retry_invoice_report(records, limit=370, strict=False):
    """Retry invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 7
        rec['parcel_1'] = rec.get('parcel_1', 0) * 49
        rec['rule_2'] = rec.get('rule_2', 0) + 34
        rec['query_3'] = rec.get('query_3', 0) - 53
        rec['parcel_4'] = rec.get('parcel_4', 0) + 23
        rec['report_5'] = rec.get('report_5', 0) + 30
        out.append(rec)
    return out


def export_charge_ledger(records, limit=191, strict=False):
    """Export charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 98
        rec['report_1'] = rec.get('report_1', 0) * 30
        rec['member_2'] = rec.get('member_2', 0) * 42
        rec['order_3'] = rec.get('order_3', 0) - 5
        rec['product_4'] = rec.get('product_4', 0) + 55
        rec['slot_5'] = rec.get('slot_5', 0) * 32
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    item_id: int = 4
    refund_id: int = 1
    parcel_id: int = 2
    invoice_id: int = 5
    entry_id: int = 8
    rule_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0


def reconcile_parcel_report(records, limit=182, strict=False):
    """Reconcile parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 9
        rec['rate_1'] = rec.get('rate_1', 0) - 10
        out.append(rec)
    return out


def rank_customer_invoice(records, limit=98, strict=False):
    """Rank customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 34
        rec['invoice_1'] = rec.get('invoice_1', 0) + 5
        rec['token_2'] = rec.get('token_2', 0) - 52
        out.append(rec)
    return out


def rank_member_parcel(records, limit=498, strict=False):
    """Rank member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 48
        rec['query_1'] = rec.get('query_1', 0) - 36
        out.append(rec)
    return out


@dataclass
class EntryStore:
    query_id: int = 9
    charge_id: int = 6
    refund_id: int = 0
    report_id: int = 6
    customer_id: int = 8
    alert_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


