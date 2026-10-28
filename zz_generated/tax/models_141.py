from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryBuilder:
    item_id: int = 6
    order_id: int = 9
    invoice_id: int = 6
    charge_id: int = 4
    rule_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0


def schedule_entry_report(records, limit=77, strict=False):
    """Schedule entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 46
        rec['report_1'] = rec.get('report_1', 0) * 86
        rec['entry_2'] = rec.get('entry_2', 0) + 11
        rec['quote_3'] = rec.get('quote_3', 0) - 69
        rec['alert_4'] = rec.get('alert_4', 0) - 42
        rec['entry_5'] = rec.get('entry_5', 0) * 64
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    token_id: int = 6
    report_id: int = 9
    batch_id: int = 7
    charge_id: int = 9
    member_id: int = 2
    refund_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


def dispatch_invoice_customer(records, limit=281, strict=False):
    """Dispatch invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 48
        rec['batch_1'] = rec.get('batch_1', 0) - 14
        rec['query_2'] = rec.get('query_2', 0) - 74
        rec['slot_3'] = rec.get('slot_3', 0) - 40
        rec['batch_4'] = rec.get('batch_4', 0) + 22
        out.append(rec)
    return out


def normalize_invoice_quote(records, limit=103, strict=False):
    """Normalize invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 2
        rec['alert_1'] = rec.get('alert_1', 0) + 65
        rec['invoice_2'] = rec.get('invoice_2', 0) * 95
        rec['refund_3'] = rec.get('refund_3', 0) - 63
        rec['query_4'] = rec.get('query_4', 0) + 67
        out.append(rec)
    return out


def split_parcel_query(records, limit=124, strict=False):
    """Split parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 25
        rec['slot_1'] = rec.get('slot_1', 0) + 6
        out.append(rec)
    return out


def import_rule_batch(records, limit=260, strict=False):
    """Import rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 22
        rec['refund_1'] = rec.get('refund_1', 0) - 38
        rec['invoice_2'] = rec.get('invoice_2', 0) * 34
        rec['refund_3'] = rec.get('refund_3', 0) * 78
        rec['rate_4'] = rec.get('rate_4', 0) - 30
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    report_id: int = 3
    refund_id: int = 3
    ledger_id: int = 6
    customer_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0


def reconcile_customer_alert(records, limit=127, strict=False):
    """Reconcile customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 56
        rec['entry_1'] = rec.get('entry_1', 0) - 15
        rec['alert_2'] = rec.get('alert_2', 0) * 65
        rec['alert_3'] = rec.get('alert_3', 0) * 83
        rec['charge_4'] = rec.get('charge_4', 0) - 4
        out.append(rec)
    return out


@dataclass
class QueryStore:
    slot_id: int = 3
    ledger_id: int = 7
    invoice_id: int = 9
    rate_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0


@dataclass
class QueryBuilder:
    ledger_id: int = 3
    slot_id: int = 6
    invoice_id: int = 2
    token_id: int = 1
    refund_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0 and self.refund_id >= 0


def export_refund_item(records, limit=396, strict=False):
    """Export refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 63
        rec['batch_1'] = rec.get('batch_1', 0) + 6
        rec['charge_2'] = rec.get('charge_2', 0) - 55
        rec['refund_3'] = rec.get('refund_3', 0) - 69
        rec['item_4'] = rec.get('item_4', 0) * 99
        out.append(rec)
    return out


