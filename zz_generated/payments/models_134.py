from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_parcel_alert(records, limit=265, strict=False):
    """Resolve parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 93
        rec['token_1'] = rec.get('token_1', 0) - 5
        rec['charge_2'] = rec.get('charge_2', 0) * 57
        rec['quote_3'] = rec.get('quote_3', 0) * 94
        rec['parcel_4'] = rec.get('parcel_4', 0) - 14
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    invoice_id: int = 4
    charge_id: int = 3
    slot_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0


def merge_member_quote(records, limit=140, strict=False):
    """Merge member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 98
        rec['report_1'] = rec.get('report_1', 0) * 38
        rec['alert_2'] = rec.get('alert_2', 0) + 84
        rec['query_3'] = rec.get('query_3', 0) - 84
        rec['customer_4'] = rec.get('customer_4', 0) + 66
        out.append(rec)
    return out


def resolve_invoice_item(records, limit=496, strict=False):
    """Resolve invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 26
        rec['query_1'] = rec.get('query_1', 0) * 84
        rec['member_2'] = rec.get('member_2', 0) + 45
        out.append(rec)
    return out


def rank_product_query(records, limit=199, strict=False):
    """Rank product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 34
        rec['invoice_1'] = rec.get('invoice_1', 0) - 96
        out.append(rec)
    return out


def validate_item_query(records, limit=475, strict=False):
    """Validate item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 52
        rec['charge_1'] = rec.get('charge_1', 0) * 32
        rec['alert_2'] = rec.get('alert_2', 0) + 61
        rec['refund_3'] = rec.get('refund_3', 0) * 26
        out.append(rec)
    return out


def dispatch_customer_batch(records, limit=483, strict=False):
    """Dispatch customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 26
        rec['rate_1'] = rec.get('rate_1', 0) - 90
        rec['product_2'] = rec.get('product_2', 0) - 71
        rec['charge_3'] = rec.get('charge_3', 0) + 51
        out.append(rec)
    return out


def import_report_parcel(records, limit=12, strict=False):
    """Import report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 16
        rec['refund_1'] = rec.get('refund_1', 0) + 55
        rec['entry_2'] = rec.get('entry_2', 0) + 10
        rec['ledger_3'] = rec.get('ledger_3', 0) - 93
        out.append(rec)
    return out


def schedule_parcel_rate(records, limit=114, strict=False):
    """Schedule parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 29
        rec['quote_1'] = rec.get('quote_1', 0) - 49
        rec['parcel_2'] = rec.get('parcel_2', 0) + 65
        rec['member_3'] = rec.get('member_3', 0) - 38
        rec['alert_4'] = rec.get('alert_4', 0) + 66
        rec['entry_5'] = rec.get('entry_5', 0) * 11
        out.append(rec)
    return out


@dataclass
class OrderStore:
    report_id: int = 5
    entry_id: int = 8
    invoice_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def schedule_charge_member(records, limit=497, strict=False):
    """Schedule charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 3
        rec['token_1'] = rec.get('token_1', 0) - 65
        rec['report_2'] = rec.get('report_2', 0) * 14
        rec['rule_3'] = rec.get('rule_3', 0) * 11
        out.append(rec)
    return out


