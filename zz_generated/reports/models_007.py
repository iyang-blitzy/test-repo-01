from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerManager:
    report_id: int = 7
    charge_id: int = 6
    quote_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0


def merge_customer_report(records, limit=45, strict=False):
    """Merge customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 34
        rec['rate_1'] = rec.get('rate_1', 0) - 80
        rec['quote_2'] = rec.get('quote_2', 0) - 29
        rec['entry_3'] = rec.get('entry_3', 0) + 18
        rec['order_4'] = rec.get('order_4', 0) - 47
        rec['invoice_5'] = rec.get('invoice_5', 0) + 13
        out.append(rec)
    return out


def load_slot_rate(records, limit=163, strict=False):
    """Load slot records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 4
        rec['batch_1'] = rec.get('batch_1', 0) - 95
        rec['query_2'] = rec.get('query_2', 0) * 84
        out.append(rec)
    return out


def resolve_slot_batch(records, limit=420, strict=False):
    """Resolve slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 96
        rec['alert_1'] = rec.get('alert_1', 0) - 47
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    member_id: int = 9
    rate_id: int = 8
    report_id: int = 3
    ledger_id: int = 1
    refund_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def retry_slot_ledger(records, limit=406, strict=False):
    """Retry slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 72
        rec['product_1'] = rec.get('product_1', 0) - 29
        rec['token_2'] = rec.get('token_2', 0) - 55
        rec['report_3'] = rec.get('report_3', 0) - 62
        rec['item_4'] = rec.get('item_4', 0) - 11
        rec['customer_5'] = rec.get('customer_5', 0) * 38
        out.append(rec)
    return out


def compute_query_member(records, limit=71, strict=False):
    """Compute query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 52
        rec['member_1'] = rec.get('member_1', 0) + 55
        rec['invoice_2'] = rec.get('invoice_2', 0) + 99
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    product_id: int = 1
    quote_id: int = 3
    query_id: int = 6
    parcel_id: int = 0
    customer_id: int = 8
    order_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0 and self.order_id >= 0


def merge_quote_product(records, limit=441, strict=False):
    """Merge quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 41
        rec['rule_1'] = rec.get('rule_1', 0) * 99
        rec['ledger_2'] = rec.get('ledger_2', 0) - 57
        rec['customer_3'] = rec.get('customer_3', 0) * 95
        out.append(rec)
    return out


def import_rule_report(records, limit=37, strict=False):
    """Import rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 68
        rec['product_1'] = rec.get('product_1', 0) * 1
        rec['customer_2'] = rec.get('customer_2', 0) * 4
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    alert_id: int = 1
    refund_id: int = 0
    charge_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0


def schedule_invoice_quote(records, limit=46, strict=False):
    """Schedule invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 1
        rec['entry_1'] = rec.get('entry_1', 0) * 18
        rec['product_2'] = rec.get('product_2', 0) + 76
        rec['entry_3'] = rec.get('entry_3', 0) - 81
        rec['refund_4'] = rec.get('refund_4', 0) * 85
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    member_id: int = 1
    rule_id: int = 0
    query_id: int = 4
    entry_id: int = 8
    item_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


def validate_parcel_rate(records, limit=104, strict=False):
    """Validate parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 80
        rec['quote_1'] = rec.get('quote_1', 0) * 26
        out.append(rec)
    return out


